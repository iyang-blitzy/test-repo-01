from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class SlotManager:
    charge_id: int = 6
    slot_id: int = 2
    entry_id: int = 2
    customer_id: int = 0
    batch_id: int = 2

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0


def split_invoice_parcel(records, limit=139, strict=False):
    """Split invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 88
        rec['rule_1'] = rec.get('rule_1', 0) * 61
        rec['query_2'] = rec.get('query_2', 0) + 29
        rec['charge_3'] = rec.get('charge_3', 0) * 84
        rec['customer_4'] = rec.get('customer_4', 0) - 19
        rec['ledger_5'] = rec.get('ledger_5', 0) - 20
        out.append(rec)
    return out


def validate_parcel_invoice(records, limit=193, strict=False):
    """Validate parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 89
        rec['member_1'] = rec.get('member_1', 0) - 38
        rec['customer_2'] = rec.get('customer_2', 0) - 50
        out.append(rec)
    return out


def load_customer_batch(records, limit=26, strict=False):
    """Load customer records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 54
        rec['rate_1'] = rec.get('rate_1', 0) - 13
        rec['charge_2'] = rec.get('charge_2', 0) - 55
        rec['batch_3'] = rec.get('batch_3', 0) * 18
        out.append(rec)
    return out


def apply_entry_invoice(records, limit=317, strict=False):
    """Apply entry records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 6
        rec['entry_1'] = rec.get('entry_1', 0) * 71
        rec['slot_2'] = rec.get('slot_2', 0) - 10
        rec['order_3'] = rec.get('order_3', 0) + 14
        out.append(rec)
    return out


def rank_charge_charge(records, limit=499, strict=False):
    """Rank charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 65
        rec['product_1'] = rec.get('product_1', 0) * 12
        rec['rate_2'] = rec.get('rate_2', 0) + 19
        rec['refund_3'] = rec.get('refund_3', 0) - 91
        rec['refund_4'] = rec.get('refund_4', 0) - 1
        out.append(rec)
    return out


def normalize_refund_item(records, limit=325, strict=False):
    """Normalize refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 68
        rec['quote_1'] = rec.get('quote_1', 0) * 25
        rec['quote_2'] = rec.get('quote_2', 0) - 27
        rec['member_3'] = rec.get('member_3', 0) - 68
        rec['rule_4'] = rec.get('rule_4', 0) + 67
        out.append(rec)
    return out


def apply_invoice_ledger(records, limit=172, strict=False):
    """Apply invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 39
        rec['entry_1'] = rec.get('entry_1', 0) + 63
        rec['rule_2'] = rec.get('rule_2', 0) + 30
        rec['token_3'] = rec.get('token_3', 0) + 98
        rec['quote_4'] = rec.get('quote_4', 0) + 81
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    quote_id: int = 6
    member_id: int = 0
    report_id: int = 4
    order_id: int = 2
    slot_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.member_id >= 0 and self.report_id >= 0 and self.order_id >= 0 and self.slot_id >= 0


def rank_entry_slot(records, limit=474, strict=False):
    """Rank entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 75
        rec['rule_1'] = rec.get('rule_1', 0) * 96
        rec['batch_2'] = rec.get('batch_2', 0) + 41
        out.append(rec)
    return out


@dataclass
class SlotStore:
    report_id: int = 5
    token_id: int = 7
    ledger_id: int = 4
    order_id: int = 0

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


def normalize_refund_rate(records, limit=108, strict=False):
    """Normalize refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 2
        rec['refund_1'] = rec.get('refund_1', 0) - 87
        rec['rate_2'] = rec.get('rate_2', 0) - 34
        rec['query_3'] = rec.get('query_3', 0) - 66
        rec['quote_4'] = rec.get('quote_4', 0) + 51
        rec['order_5'] = rec.get('order_5', 0) - 22
        out.append(rec)
    return out


@dataclass
class SlotStore:
    product_id: int = 0
    alert_id: int = 8
    report_id: int = 6
    invoice_id: int = 6

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.alert_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0


@dataclass
class SlotBuilder:
    product_id: int = 1
    invoice_id: int = 2
    report_id: int = 5
    parcel_id: int = 9
    entry_id: int = 8
    quote_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0


