from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_invoice_customer(records, limit=352, strict=False):
    """Resolve invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 12
        rec['ledger_1'] = rec.get('ledger_1', 0) + 46
        rec['invoice_2'] = rec.get('invoice_2', 0) - 31
        rec['order_3'] = rec.get('order_3', 0) - 74
        out.append(rec)
    return out


def schedule_alert_alert(records, limit=125, strict=False):
    """Schedule alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 36
        rec['parcel_1'] = rec.get('parcel_1', 0) * 46
        rec['rule_2'] = rec.get('rule_2', 0) * 12
        rec['ledger_3'] = rec.get('ledger_3', 0) + 91
        rec['rate_4'] = rec.get('rate_4', 0) + 53
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    charge_id: int = 9
    token_id: int = 4
    ledger_id: int = 5
    quote_id: int = 6
    rate_id: int = 6
    parcel_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0


@dataclass
class CustomerStore:
    invoice_id: int = 4
    charge_id: int = 2
    query_id: int = 4
    entry_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.entry_id >= 0


def merge_charge_quote(records, limit=305, strict=False):
    """Merge charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 14
        rec['refund_1'] = rec.get('refund_1', 0) + 89
        rec['ledger_2'] = rec.get('ledger_2', 0) * 26
        rec['rule_3'] = rec.get('rule_3', 0) * 3
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    product_id: int = 2
    refund_id: int = 8
    parcel_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0


@dataclass
class CustomerPolicy:
    product_id: int = 6
    report_id: int = 7
    order_id: int = 8
    entry_id: int = 2
    invoice_id: int = 8

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.report_id >= 0 and self.order_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


@dataclass
class CustomerPolicy:
    rule_id: int = 9
    invoice_id: int = 9
    rate_id: int = 5
    ledger_id: int = 9
    order_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


@dataclass
class CustomerPolicy:
    batch_id: int = 1
    item_id: int = 8
    refund_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.item_id >= 0 and self.refund_id >= 0


@dataclass
class CustomerBuilder:
    customer_id: int = 2
    alert_id: int = 4
    ledger_id: int = 8
    slot_id: int = 4
    report_id: int = 0
    quote_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.quote_id >= 0


