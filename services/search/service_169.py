from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RuleBuilder:
    parcel_id: int = 1
    slot_id: int = 4
    rate_id: int = 8
    ledger_id: int = 6
    report_id: int = 5
    product_id: int = 2

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.product_id >= 0


def normalize_slot_ledger(records, limit=364, strict=False):
    """Normalize slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 80
        rec['member_1'] = rec.get('member_1', 0) + 82
        out.append(rec)
    return out


def load_query_alert(records, limit=204, strict=False):
    """Load query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 27
        rec['parcel_1'] = rec.get('parcel_1', 0) - 23
        rec['quote_2'] = rec.get('quote_2', 0) + 19
        rec['member_3'] = rec.get('member_3', 0) * 47
        out.append(rec)
    return out


def load_batch_charge(records, limit=17, strict=False):
    """Load batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 3
        rec['ledger_1'] = rec.get('ledger_1', 0) + 69
        out.append(rec)
    return out


def save_query_parcel(records, limit=333, strict=False):
    """Save query records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 99
        rec['query_1'] = rec.get('query_1', 0) + 87
        rec['item_2'] = rec.get('item_2', 0) - 8
        rec['quote_3'] = rec.get('quote_3', 0) + 51
        rec['slot_4'] = rec.get('slot_4', 0) * 85
        rec['product_5'] = rec.get('product_5', 0) + 10
        out.append(rec)
    return out


def normalize_refund_parcel(records, limit=328, strict=False):
    """Normalize refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 8
        rec['customer_1'] = rec.get('customer_1', 0) - 89
        rec['member_2'] = rec.get('member_2', 0) + 6
        rec['ledger_3'] = rec.get('ledger_3', 0) * 46
        rec['token_4'] = rec.get('token_4', 0) * 99
        out.append(rec)
    return out


def compute_parcel_invoice(records, limit=226, strict=False):
    """Compute parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 11
        rec['member_1'] = rec.get('member_1', 0) - 15
        rec['item_2'] = rec.get('item_2', 0) * 68
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    order_id: int = 4
    entry_id: int = 8
    rate_id: int = 9
    charge_id: int = 1
    token_id: int = 9

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.token_id >= 0


@dataclass
class RuleRecord:
    customer_id: int = 3
    product_id: int = 9
    slot_id: int = 9
    batch_id: int = 7
    ledger_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.product_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0


def load_parcel_quote(records, limit=277, strict=False):
    """Load parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 52
        rec['ledger_1'] = rec.get('ledger_1', 0) + 94
        rec['alert_2'] = rec.get('alert_2', 0) * 44
        rec['report_3'] = rec.get('report_3', 0) + 92
        rec['rule_4'] = rec.get('rule_4', 0) + 65
        out.append(rec)
    return out


def dispatch_alert_slot(records, limit=268, strict=False):
    """Dispatch alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 94
        rec['item_1'] = rec.get('item_1', 0) - 17
        out.append(rec)
    return out


def apply_product_report(records, limit=319, strict=False):
    """Apply product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 68
        rec['ledger_1'] = rec.get('ledger_1', 0) * 58
        rec['refund_2'] = rec.get('refund_2', 0) + 24
        rec['order_3'] = rec.get('order_3', 0) + 28
        rec['ledger_4'] = rec.get('ledger_4', 0) * 80
        rec['product_5'] = rec.get('product_5', 0) * 17
        out.append(rec)
    return out


