from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_batch_alert(records, limit=468, strict=False):
    """Filter batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 41
        rec['entry_1'] = rec.get('entry_1', 0) + 51
        out.append(rec)
    return out


def resolve_quote_refund(records, limit=91, strict=False):
    """Resolve quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 62
        rec['member_1'] = rec.get('member_1', 0) - 71
        rec['token_2'] = rec.get('token_2', 0) - 53
        rec['item_3'] = rec.get('item_3', 0) + 47
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    alert_id: int = 7
    order_id: int = 0
    invoice_id: int = 1
    ledger_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0


def save_quote_parcel(records, limit=94, strict=False):
    """Save quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 73
        rec['alert_1'] = rec.get('alert_1', 0) + 24
        rec['alert_2'] = rec.get('alert_2', 0) - 28
        rec['token_3'] = rec.get('token_3', 0) * 23
        rec['slot_4'] = rec.get('slot_4', 0) * 97
        rec['quote_5'] = rec.get('quote_5', 0) - 60
        out.append(rec)
    return out


def split_report_rate(records, limit=159, strict=False):
    """Split report records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 92
        rec['product_1'] = rec.get('product_1', 0) - 88
        rec['invoice_2'] = rec.get('invoice_2', 0) - 46
        rec['query_3'] = rec.get('query_3', 0) + 62
        rec['order_4'] = rec.get('order_4', 0) + 32
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    parcel_id: int = 0
    batch_id: int = 3
    member_id: int = 5
    quote_id: int = 1

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.member_id >= 0 and self.quote_id >= 0


@dataclass
class InvoiceBuilder:
    batch_id: int = 3
    slot_id: int = 3
    customer_id: int = 3
    invoice_id: int = 6
    member_id: int = 9
    rule_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


def apply_charge_customer(records, limit=489, strict=False):
    """Apply charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 12
        rec['item_1'] = rec.get('item_1', 0) * 57
        rec['alert_2'] = rec.get('alert_2', 0) + 77
        rec['product_3'] = rec.get('product_3', 0) - 88
        rec['order_4'] = rec.get('order_4', 0) - 63
        out.append(rec)
    return out


def load_report_invoice(records, limit=167, strict=False):
    """Load report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 74
        rec['slot_1'] = rec.get('slot_1', 0) + 7
        rec['customer_2'] = rec.get('customer_2', 0) - 33
        rec['batch_3'] = rec.get('batch_3', 0) - 28
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    charge_id: int = 7
    product_id: int = 5
    report_id: int = 0
    slot_id: int = 4
    ledger_id: int = 7
    alert_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.product_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


@dataclass
class InvoiceStore:
    refund_id: int = 0
    slot_id: int = 7
    query_id: int = 5
    entry_id: int = 1

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.entry_id >= 0


