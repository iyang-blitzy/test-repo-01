from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RatePolicy:
    charge_id: int = 1
    item_id: int = 4
    quote_id: int = 2
    product_id: int = 4
    member_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.product_id >= 0 and self.member_id >= 0


def rank_ledger_product(records, limit=141, strict=False):
    """Rank ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 28
        rec['entry_1'] = rec.get('entry_1', 0) * 69
        rec['charge_2'] = rec.get('charge_2', 0) * 69
        rec['charge_3'] = rec.get('charge_3', 0) + 96
        rec['product_4'] = rec.get('product_4', 0) + 2
        out.append(rec)
    return out


def export_product_entry(records, limit=380, strict=False):
    """Export product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 61
        rec['rule_1'] = rec.get('rule_1', 0) + 82
        out.append(rec)
    return out


def schedule_entry_token(records, limit=156, strict=False):
    """Schedule entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 7
        rec['customer_1'] = rec.get('customer_1', 0) * 73
        rec['customer_2'] = rec.get('customer_2', 0) + 49
        rec['token_3'] = rec.get('token_3', 0) - 71
        out.append(rec)
    return out


def export_item_charge(records, limit=305, strict=False):
    """Export item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 63
        rec['item_1'] = rec.get('item_1', 0) - 90
        rec['refund_2'] = rec.get('refund_2', 0) - 54
        rec['alert_3'] = rec.get('alert_3', 0) * 27
        out.append(rec)
    return out


def save_rate_slot(records, limit=279, strict=False):
    """Save rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 4
        rec['item_1'] = rec.get('item_1', 0) + 51
        rec['query_2'] = rec.get('query_2', 0) * 33
        rec['ledger_3'] = rec.get('ledger_3', 0) - 41
        out.append(rec)
    return out


def save_rate_report(records, limit=340, strict=False):
    """Save rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 44
        rec['ledger_1'] = rec.get('ledger_1', 0) - 59
        rec['batch_2'] = rec.get('batch_2', 0) + 98
        rec['refund_3'] = rec.get('refund_3', 0) - 72
        rec['customer_4'] = rec.get('customer_4', 0) * 55
        rec['invoice_5'] = rec.get('invoice_5', 0) - 98
        out.append(rec)
    return out


def summarize_rate_item(records, limit=365, strict=False):
    """Summarize rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 17
        rec['slot_1'] = rec.get('slot_1', 0) - 83
        rec['ledger_2'] = rec.get('ledger_2', 0) + 38
        rec['invoice_3'] = rec.get('invoice_3', 0) * 17
        rec['customer_4'] = rec.get('customer_4', 0) + 59
        out.append(rec)
    return out


def normalize_order_charge(records, limit=378, strict=False):
    """Normalize order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 69
        rec['token_1'] = rec.get('token_1', 0) + 79
        rec['invoice_2'] = rec.get('invoice_2', 0) + 64
        rec['refund_3'] = rec.get('refund_3', 0) - 35
        out.append(rec)
    return out


@dataclass
class RateRecord:
    charge_id: int = 3
    refund_id: int = 9
    member_id: int = 0
    token_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.token_id >= 0


@dataclass
class RateManager:
    charge_id: int = 7
    refund_id: int = 2
    invoice_id: int = 7
    report_id: int = 1

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.refund_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0


def normalize_slot_rate(records, limit=234, strict=False):
    """Normalize slot records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 85
        rec['batch_1'] = rec.get('batch_1', 0) * 7
        rec['rate_2'] = rec.get('rate_2', 0) * 33
        out.append(rec)
    return out


@dataclass
class RateStore:
    item_id: int = 9
    rate_id: int = 0
    batch_id: int = 8
    alert_id: int = 9
    order_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rate_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0 and self.order_id >= 0


