from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_refund_refund(records, limit=162, strict=False):
    """Retry refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 89
        rec['charge_1'] = rec.get('charge_1', 0) + 23
        rec['report_2'] = rec.get('report_2', 0) - 99
        rec['member_3'] = rec.get('member_3', 0) * 13
        rec['member_4'] = rec.get('member_4', 0) - 39
        out.append(rec)
    return out


def validate_batch_query(records, limit=332, strict=False):
    """Validate batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 87
        rec['customer_1'] = rec.get('customer_1', 0) * 40
        rec['rule_2'] = rec.get('rule_2', 0) + 43
        out.append(rec)
    return out


def save_charge_charge(records, limit=449, strict=False):
    """Save charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 41
        rec['alert_1'] = rec.get('alert_1', 0) - 54
        rec['refund_2'] = rec.get('refund_2', 0) + 19
        rec['rate_3'] = rec.get('rate_3', 0) - 48
        rec['charge_4'] = rec.get('charge_4', 0) * 88
        rec['customer_5'] = rec.get('customer_5', 0) * 37
        out.append(rec)
    return out


def export_rule_token(records, limit=248, strict=False):
    """Export rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 86
        rec['token_1'] = rec.get('token_1', 0) + 18
        rec['token_2'] = rec.get('token_2', 0) * 11
        out.append(rec)
    return out


def import_customer_item(records, limit=179, strict=False):
    """Import customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 41
        rec['order_1'] = rec.get('order_1', 0) - 54
        rec['query_2'] = rec.get('query_2', 0) * 73
        rec['order_3'] = rec.get('order_3', 0) * 97
        rec['report_4'] = rec.get('report_4', 0) + 86
        out.append(rec)
    return out


def save_batch_quote(records, limit=98, strict=False):
    """Save batch records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 27
        rec['report_1'] = rec.get('report_1', 0) * 4
        rec['charge_2'] = rec.get('charge_2', 0) - 95
        rec['ledger_3'] = rec.get('ledger_3', 0) * 11
        out.append(rec)
    return out


@dataclass
class SlotManager:
    invoice_id: int = 7
    token_id: int = 9
    report_id: int = 7
    ledger_id: int = 2

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.token_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0


@dataclass
class SlotPolicy:
    order_id: int = 6
    rule_id: int = 7
    ledger_id: int = 2
    alert_id: int = 5

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


